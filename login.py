import os
from nicegui import app, ui

app.add_static_files('/static', '.')

PORT = int(os.getenv('PORT', '8080'))


@ui.page('/')
def inicio():
    render_login()


@ui.page('/login')
def login_page():
    render_login()


def render_login():
    ui.colors(primary='#1e3a8a')

    with ui.header().classes('bg-blue-950 text-white p-4 flex justify-between items-center shadow-lg'):
        with ui.row().classes('items-center gap-3'):
            ui.icon('fact_check', size='30px').classes('text-blue-300')
            ui.label('Sistema de Controle Interno').classes('text-xl font-bold tracking-wide')
        ui.label('Acesso ao Sistema').classes('text-sm text-blue-200 hidden sm:block')

    with ui.column().classes('w-full min-h-[82vh] items-center justify-center p-4 bg-gray-50'):
        with ui.card().classes('w-full max-w-md p-7 rounded-2xl shadow-xl border border-gray-100 bg-white'):
            with ui.column().classes('w-full items-center justify-center mb-4'):
                ui.image('/static/controle.png').props('fit=contain').classes('w-36 h-28 object-contain')
                ui.label('Sistema de Controle Interno').classes('text-xl font-extrabold text-blue-950 mt-2')
                ui.label('Acesso provisoriamente aberto').classes('text-xs text-gray-500')

            ui.label(
                'Por enquanto, não é necessário informar usuário ou senha.'
            ).classes(
                'w-full text-xs text-blue-900 bg-blue-50 p-3 rounded-lg border border-blue-200 text-center'
            )

            def acessar():
                ui.navigate.to('/main.py')

            ui.button(
                'Acessar',
                icon='login',
                on_click=acessar,
            ).classes(
                'w-full bg-blue-900 text-white font-bold py-2.5 rounded-lg mt-4 shadow-md'
            ).props('no-caps')

    with ui.footer().classes('bg-gray-100 text-gray-600 p-3 text-center text-xs border-t'):
        ui.label('Sistema de Controle Interno © 2026')


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(
        host='0.0.0.0',
        port=PORT,
        reload=False,
        title='Sistema de Controle Interno',
        storage_secret=os.getenv('STORAGE_SECRET', 'controle-interno-secret-2026'),
    )
