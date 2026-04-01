from nicegui import ui

# --- LOGIK FÜR DEN BARCODE-SCANNER ---
def handle_scan(e):
    if e.value:
        ui.notify(f'Barcode erkannt: {e.value}', color='positive', icon='qr_code_2')
        # Hier kann später die Verbindung zum Arduino oder zur Datenbank rein
        print(f"Daten für Arduino: {e.value}")
        e.value = '' # Feld leeren für den nächsten Scan

# --- STARTSEITE ---
@ui.page("/")
def main_page():
    # Gemeinsamer Header für alle Seiten
    with ui.header().classes('bg-white/80 backdrop-blur-md text-black border-b border-black/5 items-center justify-between px-8 py-4 shadow-none').style('z-index: 1000'):
        ui.label('CORP_SYSTEMS').classes('text-xl font-black tracking-widest')
        
        with ui.row().classes('items-center gap-4'):
            # Neue Navigations-Buttons
            ui.button('Bestand', on_click=lambda: ui.navigate.to('/bestand')).props('flat').classes('font-bold')
            ui.button('Schüler', on_click=lambda: ui.navigate.to('/schueler')).props('flat').classes('font-bold')
            
            ui.label('System Status: Online').classes('text-[10px] font-bold uppercase text-green-500 tracking-widest mr-4')
            ui.button('Login').props('unelevated').classes('bg-black text-white px-8 py-2 font-bold hover:scale-105 transition-transform')

    # Content der Startseite
    with ui.column().classes('w-full h-screen items-center justify-center gap-6 px-4 -mt-20'):
        with ui.element('div').classes('absolute top-1/4 left-1/2 -translate-x-1/2 -z-10'):
            ui.label('CORE').classes('text-[25vw] font-black text-black/[0.02] select-none')

        with ui.column().classes('items-center gap-0'):
            ui.label('The Next Generation of').classes('text-sm font-bold uppercase tracking-[0.5em] text-grey-4 mb-2')
            ui.label('ARDUINO').classes('text-8xl font-black tracking-tighter leading-none')
            ui.label('LOAN SYSTEM.').classes('text-8xl font-black tracking-tighter leading-none text-grey-2')

        ui.label('Verwalte Hardware-Bestände und Schüler-Ausleihen per Barcode-Scan.') \
            .classes('max-w-md text-center text-grey-5 font-medium leading-relaxed mt-4')

        with ui.row().classes('mt-8 gap-4'):
            ui.button('Bestand öffnen', on_click=lambda: ui.navigate.to('/bestand')) \
                .props('unelevated') \
                .classes('bg-black text-white px-10 py-6 text-lg font-bold shadow-2xl hover:bg-grey-9 transition-all')

# --- SEITE: BESTANDSLISTE (Hier wird gescannt) ---
@ui.page("/bestand")
def inventory_page():
    # Header wiederholen (oder in eine Funktion auslagern)
    with ui.header().classes('bg-white/80 backdrop-blur-md text-black border-b border-black/5 items-center justify-between px-8 py-4'):
        ui.label('BESTANDSMANAGEMENT').classes('text-xl font-black tracking-widest cursor-pointer').on('click', lambda: ui.navigate.to('/'))
        ui.button('Zurück', on_click=lambda: ui.navigate.to('/')).props('flat')

    with ui.column().classes('w-full p-12 items-center'):
        ui.label('Scanner bereit').classes('text-sm font-bold text-green-500 uppercase tracking-widest')
        ui.label('Artikel scannen').classes('text-5xl font-black mb-8')
        
        # Das Eingabefeld für den Barcodescanner
        # autofocus sorgt dafür, dass der Scanner sofort losschreiben kann
        with ui.card().classes('p-8 w-full max-w-xl shadow-lg border-2 border-black/5'):
            ui.input(label='Barcode-Eingabe', placeholder='Scanner betätigen...', on_change=handle_scan) \
                .props('autofocus outlined clearable') \
                .classes('w-full text-2xl')
            
            ui.label('Tipp: Schließe den Scanner per USB an. Er fungiert als Tastatur.').classes('text-grey-4 text-xs mt-4')

        # Platzhalter für die Liste
        with ui.column().classes('w-full max-w-4xl mt-12'):
            ui.label('Aktueller Lagerbestand').classes('text-2xl font-bold border-b w-full pb-2')
            ui.label('Bisher keine Artikel in der Liste.').classes('mt-4 italic text-grey-5')

# --- SEITE: SCHÜLERLISTE ---
@ui.page("/schueler")
def students_page():
    with ui.header().classes('bg-white/80 backdrop-blur-md text-black border-b border-black/5 items-center justify-between px-8 py-4'):
        ui.label('SCHÜLER-HUB').classes('text-xl font-black tracking-widest cursor-pointer').on('click', lambda: ui.navigate.to('/'))
        ui.button('Zurück', on_click=lambda: ui.navigate.to('/')).props('flat')

    with ui.column().classes('w-full p-12'):
        ui.label('Übersicht der Ausleiher').classes('text-5xl font-black mb-8')
        
        with ui.row().classes('w-full gap-4'):
            # Beispiel-Card für einen Schüler
            with ui.card().classes('p-6 border border-black/5 shadow-none'):
                ui.label('Max Mustermann').classes('text-xl font-bold')
                ui.label('Ausgeliehen: Arduino Uno, Ultraschallsensor').classes('text-sm text-grey-6')
                ui.badge('Status: Aktiv', color='blue')

# Starten der App
ui.run(title="Lernfeld 5 - Admin", host='0.0.0.0', port=8080)