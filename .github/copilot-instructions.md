# Cargo Bot - AI Coding Agent Instructions

## Project Overview

**Cargo Bot** is a Telegram-based cargo tracking and management system for Japan-Uzbekistan shipments. The bot manages shipment records, provides user profiles, admin dashboards, and data export functionality. Core language: **Python 3.x with aiogram 3.7.0**

## Architecture & Key Components

### Database Layer (`cargo.db` - SQLite)
- **Table**: `shipments` with 12 columns storing complete shipment metadata
- **Key fields**: `id` (hex string), `user_id`, `direction`, `weight`, `photo_file_id`, `sender_name`, `receiver_name`, `receiver_address`, `payment_status`, `notes`, `created_at`
- **Database functions** (lines ~50-160 in `bot.py`): `init_db()`, `save_shipment()`, `get_shipment()`, `get_all_shipments()`, `get_user_shipments()`, `delete_shipment()`, `update_shipment()`, `get_statistics()`, `export_to_csv()`

### Telegram Handler Architecture (aiogram 3.7)
Uses **FSM (Finite State Machines)** for multi-step user flows:
- `NewShipment`: Direction → Place confirm → Weight → Photo → Description → Sender → Receiver → Address → Payment → Notes
- `CheckShipment`: ID search flow
- `EditShipment`: Shipment modification flow

Key handlers:
- **Main menu** (`start_cmd`): Shows options for users and admins
- **Send shipment** (`send_start`): Initiates multi-step form with state management
- **Admin panel** (`admin_panel`): Routes to statistics, all shipments view, CSV export
- **Callback queries**: `send_to_group:shipment_id` for group message forwarding

### Configuration & Secrets
- `.env` file: `BOT_TOKEN` (required, from BotFather), `ADMIN_ID` (Telegram numeric ID for admin-only features), `GROUP_ID` (optional, for group message forwarding)
- Admin access: Checked via `if message.from_user.id != ADMIN_ID` pattern (see line ~370)

### Keyboard System
- **Reply keyboards**: Defined as functions (`kb_main()`, `kb_direction()`, `kb_admin()`, etc.) returning `ReplyKeyboardMarkup`
- **Inline keyboards**: Used for copy/forward actions with `InlineKeyboardButton` callbacks
- **Emoji naming convention**: Buttons use emoji prefixes (📦 for shipments, 👤 for profile, ⚙️ for admin, etc.)

## Critical Developer Workflows

### Local Development
```bash
# Activate virtual environment (Windows PowerShell)
& ./venv/Scripts/Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run bot locally
python bot.py
```

### Windows Service Deployment
Uses **NSSM** (Non-Sucking Service Manager) for persistent background execution:
- Scripts: `install_nssm_service.ps1`, `install_nssm_service_fixed.ps1`
- Runner: `nssm_run.cmd` (wrapper for Python execution)
- Logs: `logs/out.log` (stdout), `logs/err.log` (stderr)
- **Important**: Service runs with persistent environment - changes to `.env` require service restart

### Verification
- `check_bot.py`: Validates configuration, dependencies, and database connectivity
- Log files: Check `logs/err.log` for runtime errors, `logs/out.log` for operational messages

## Project-Specific Patterns & Conventions

### Shipment ID Generation
- 10-character hex string: `secrets.token_hex(5)` (see `send_start` handler)
- Used as primary key in database; displayed to users for lookup

### Pricing Calculation
- Constant `PRICE_PER_KG_YEN = 2000` (hardcoded line ~35)
- Revenue = weight (kg) × 2000 yen per kg, calculated in statistics only

### State Data Persistence
FSM context stores all shipment data during multi-step form:
```python
await state.update_data(direction=..., weight=..., sender_name=...)
data = await state.get_data()  # Retrieve all collected data
```

### Direction Enum Pattern
Two hardcoded directions (no enum class):
- `"🇯🇵 Yaponiyadan → 🇺🇿 Uzbekistonga"` (Japan to Uzbekistan)
- `"🇺🇿 Uzbekistondan → 🇯🇵 Yaponiyaga"` (Uzbekistan to Japan)

Used in database queries with `LIKE` pattern matching: `direction LIKE '%Yaponiyadan%'`

### Admin-Only Feature Pattern
```python
if message.from_user.id != ADMIN_ID:
    await message.answer("❌ Ruxsat yo'q!")
    return
# Admin code here
```

### CSV Export Format
- Headers: ID, User ID, Direction, Weight (kg), Description, Sender, Receiver, Address, Payment Status, Notes, Created At
- Output: `StringIO` buffer (not persisted by default; saved to `shipments_export.csv` on user download)
- Exported with `csv.writer`; all rows in creation order (DESC)

## Integration Points & Dependencies

### External Services
1. **Telegram Bot API** (via aiogram): Token-based authentication, message/callback handling, file storage
2. **File storage**: Photos stored via Telegram's `photo_file_id` (not local disk)
3. **Windows Task Scheduler / NSSM**: Service management for persistent execution

### Intra-Component Communication
- **Bot ↔ Database**: Synchronous SQLite3 calls block event loop; single-threaded design
- **Telegram updates ↔ FSM**: aiogram dispatcher routes all updates; state machine handles flow
- **Admin panel ↔ Statistics**: `get_statistics()` function aggregates DB data; no caching

### Data Flow Example (Send Shipment)
1. User: `📦 Yukni jo'natish` → `send_start` handler sets FSM state
2. Bot: Prompts for direction → `direction_chosen` collects choice
3. Bot: Prompts for weight → `weight_get` validates float
4. Bot: Prompts for photo → `photo_get` stores Telegram `file_id`
5. Bot: Prompts for description, sender, receiver, address, payment, notes → respective handlers collect
6. Bot: `send_end` generates ID, saves to DB, shows confirmation with inline copy/forward buttons
7. User can click "📌 ID ni nusxalash" (copy) or "📤 Guruhga yuborish" (forward to group)

## Documentation & Reference Files

- `START_HERE.md`: Entry point for new users; covers setup and basic features
- `FULL_DOCUMENTATION.md`: Complete feature list with database schema
- `QUICK_SETUP.md`: Abbreviated setup and feature overview
- `CHANGES.md`: Feature summary table and new handler list
- `README_NEW_FEATURES.md`: Detailed new feature descriptions
- `SEND_TO_GROUP.md`: Group forwarding feature details

## Common Modifications

### Adding a New Shipment Field
1. Add column to `CREATE TABLE` in `init_db()`
2. Add parameter to `save_shipment()`, `get_*_shipments()` functions
3. Add FSM state and handler in `NewShipment` workflow
4. Update `update_shipment()` allowed fields
5. Add to CSV export headers and query

### Changing Prices or Direction Names
- Price: Update `PRICE_PER_KG_YEN` constant (line ~35)
- Directions: Update `kb_direction()` buttons and all direction-checking queries (use `LIKE` pattern matching to avoid hardcoding)

### Adding Admin-Only Feature
1. Create handler with `if message.from_user.id != ADMIN_ID: return`
2. Add button to `kb_admin()` keyboard
3. Route from `admin_panel` handler via `F.text == "button text"` filter
