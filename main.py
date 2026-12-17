import os

from nicegui import ui

# Importa o login.py para registrar as rotas de acesso (/ e /login).
# O arquivo login.py permanece responsável apenas pela tela de login.
import login  # type: ignore[import-not-found]  # noqa: F401, E402


PORT = int(os.environ.get('PORT', 8080))


SISTEMAS = [
    {
        'nome': 'Contratos',
        'descricao': 'Monitoramento e amostragem de contratos, aditivos, vigências e fiscais.',
        'url': 'https://prefeitura-contratos.onrender.com',
        'logo': '/static/contratual.png',
        'cor': '#0f766e',
    },
    {
        'nome': 'Balanços',
        'descricao': 'Consulta dos balanços orçamentário, patrimonial, financeiro e de variações patrimoniais.',
        'url': 'https://balancos.onrender.com',
        'logo': '/static/balancos.png',
        'cor': '#1d4ed8',
    },
    {
        'nome': 'Receitas e Despesas',
        'descricao': 'Acompanhamento de receitas, despesas, alertas e concentração por período.',
        'url': 'https://controle-interno-cdrm.onrender.com',
        'logo': '/static/receita_despesa.png',
        'cor': '#b45309',
    },
]


@ui.page('/main.py')
def main_page():
    ui.colors(primary='#1e3a8a')

    with ui.header().classes('bg-blue-950 text-white p-4 flex justify-between items-center shadow-lg'):
        with ui.row().classes('items-center gap-3'):
            ui.icon('account_balance', size='32px').classes('text-blue-300')
            ui.label('Sistema de Controle Interno').classes('text-2xl font-bold tracking-wide')
        ui.button(
            'Sair',
            icon='logout',
            on_click=lambda: ui.navigate.to('/login'),
        ).classes('bg-blue-800 text-white text-xs').props('dense no-caps')

    with ui.column().classes('w-full p-6 max-w-6xl mx-auto items-center'):
        with ui.column().classes('text-center my-6'):
            ui.label('Controle Interno').classes('text-3xl font-extrabold text-gray-800 mb-2')
            ui.label('Selecione abaixo o sistema que deseja acessar:').classes('text-base text-gray-600')

        with ui.grid().classes('w-full grid-cols-1 md:grid-cols-3 gap-6 my-4 max-w-6xl'):
            for sistema in SISTEMAS:
                with ui.link(target=sistema['url'], new_tab=True).classes('no-underline w-full'):
                    with ui.card().classes(
                        'p-6 flex flex-col items-center justify-between shadow-md hover:shadow-2xl '
                        'transition-all duration-300 transform hover:-translate-y-2 rounded-xl '
                        'border border-gray-100 h-full w-full'
                    ):
                        with ui.column().classes('w-full h-44 items-center justify-center mb-2 overflow-hidden'):
                            ui.image(sistema['logo']).props('fit=contain').classes('w-full h-full')

                        ui.label(sistema['nome']).classes(
                            'text-base font-semibold text-gray-800 text-center mb-1'
                        )
                        ui.label(sistema['descricao']).classes(
                            'text-sm text-gray-500 text-center mb-6 flex-grow'
                        )
                        ui.button('Acessar Sistema ↗').classes(
                            'w-full text-white font-bold py-2 rounded-lg shadow-sm pointer-events-none'
                        ).style(f'background-color: {sistema["cor"]}')

    with ui.footer().classes('bg-gray-100 text-gray-600 p-4 text-center text-sm border-t mt-12'):
        ui.label('Sistema de Controle Interno — Francisco Morato © 2026')


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(
        host='0.0.0.0',
        port=PORT,
        reload=False,
        title='Sistema de Controle Interno',
        storage_secret=os.getenv('STORAGE_SECRET', 'controle-interno-secret-2026'),
    )

