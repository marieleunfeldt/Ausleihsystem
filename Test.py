from nicegui import ui
from Frontend.Utils.UiManager import *
import Frontend.adminSites.login as login
import Frontend.Utils.RouteManager as rm

# User Sites
import Frontend.Utils.ApiEndpoint as ApiEndpoint
import Frontend.userSites.products as products
import Frontend.userSites.orders as orders
import Frontend.userSites.orderHistory as orderHistory
import Frontend.userSites.orderHistoryDetail as orderHistoryDetail
import Frontend.userSites.settings as settings

# Admin Sites
import Frontend.adminSites.dashboard as dashboard
import Frontend.adminSites.createProduct as createProduct
import Frontend.adminSites.apiManagment as apiManagment
import Frontend.adminSites.order_managment as orderManagment
import Frontend.adminSites.customer_hub as customerHub
import Frontend.adminSites.productInsigts as productInsigts
import Frontend.adminSites.productAnalystic as productAnalytics

import time

# Test Site
@ui.page(rm.MAIN_PAGE)
async def main_page():
    if rm.HAS_LOGIN == True:
        return rm.goto(rm.MAIN_PAGE)

    with ui.header().classes('bg-white/80 backdrop-blur-md text-black border-b border-black/5 items-center justify-between px-8 py-4 shadow-none').style('z-index: 1000'):
        ui.label('CORP_SYSTEMS').classes('text-xl font-black tracking-widest')
        
        with ui.row().classes('items-center gap-4'):
            ui.label('System Status: Online').classes('text-[10px] font-bold uppercase text-green-500 tracking-widest mr-4')
            ui.button('Login', on_click=lambda: rm.goto(rm.LOGIN_PAGE)) \
                .props('unelevated') \
                .classes(f'{R_50} bg-black text-white px-8 py-2 font-bold hover:scale-105 transition-transform')

    with ui.column().classes('w-full h-screen items-center justify-center gap-6 px-4 -mt-20'):
        with ui.element('div').classes('absolute top-1/4 left-1/2 -translate-x-1/2 -z-10'):
            ui.label('CORE').classes('text-[25vw] font-black text-black/[0.02] select-none')

        with ui.column().classes('items-center gap-0'):
            ui.label('The Next Generation of').classes('text-sm font-bold uppercase tracking-[0.5em] text-grey-4 mb-2')
            ui.label('SYSTEM').classes('text-8xl font-black tracking-tighter leading-none')
            ui.label('MANAGEMENT.').classes('text-8xl font-black tracking-tighter leading-none text-grey-2')

        ui.label('Sichere API-Keys, präzise Analytics und nahtlose Hardware-Integration in einer Oberfläche.') \
            .classes('max-w-md text-center text-grey-5 font-medium leading-relaxed mt-4')

        with ui.row().classes('mt-8 gap-4'):
            ui.button('Get Started', on_click=lambda: rm.goto(rm.LOGIN_PAGE)) \
                .props('unelevated') \
                .classes(f'{R_50} bg-black text-white px-10 py-6 text-lg font-bold shadow-2xl hover:bg-grey-9 transition-all')
            
            ui.button('Documentation', icon='menu_book') \
                .props('flat') \
                .classes(f'{R_50} text-black font-bold px-8 py-6')

        with ui.row().classes('fixed bottom-12 w-full justify-center gap-12 text-[10px] font-bold text-grey-4 uppercase tracking-[0.2em]'):
            ui.label('End-to-End Encrypted')
            ui.label('Enterprise Ready')
            ui.label('Global Infrastructure')

@ui.page(rm.LOGIN_PAGE)
async def login_page():
    if rm.HAS_LOGIN == True:
        rm.goto(rm.LOGIN_PAGE)

    await login.get_login_page()

#
#   User Sites
#
@ui.page(rm.PRODUCT)
async def product_page():
    if rm.checkManuelUrlChange(aIsMultiPage=True): return rm.goto(rm.MAIN_PAGE)
    main_bar()
    nav_bar()
    await products.get_product_page()

@ui.page(rm.ORDERS)
async def cart_page():
    if rm.checkManuelUrlChange(): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await orders.get_cart_page()

@ui.page(rm.ORDER_HISTORY)
async def history_page():
    if rm.checkManuelUrlChange(): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await orderHistory.get_history_page()

@ui.page(rm.ORDER_HISTORY_DETAIL + "/{kunden_id}/{bestell_id}")
async def history_detail_page(kunden_id: str, bestell_id: str):
    if rm.checkManuelUrlChange(aIsMultiPage=True): return rm.goto(rm.MAIN_PAGE)
    if rm.KUNDEN_ID != kunden_id and rm.IS_ADMIN == False: return ui.navigate.back()

    main_bar()
    nav_bar()
    await orderHistoryDetail.get_order_detail_page(kunden_id, bestell_id)

@ui.page(rm.SETTINGS)
async def settings_page():
    if rm.checkManuelUrlChange(aIsMultiPage=True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await settings.get_settings_page()

#
#   Admin Sites
#
@ui.page(rm.DASHBOARD)
async def dashboard_page():
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await dashboard.get_admin_dashboard()

@ui.page(rm.CREATE_PRODUCT)
async def create_product_page():
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await createProduct.get_create_product_page()

@ui.page(rm.API_MANAGMENT)
async def api_managment_page():
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await apiManagment.get_api_management_page()

@ui.page(rm.ORDER_MANAGMENT + "/{aStatus}")
async def order_managment_page(aStatus:str):
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await orderManagment.get_order_management_page(aStatus)

@ui.page(rm.CUSTOMER_HUB)
async def customer_hub_page():
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await customerHub.get_customer_hub_page()

@ui.page(rm.PRODUCT_INSIGHTS)
async def product_insigts_page():
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await productInsigts.get_product_insights_page()

@ui.page(rm.PRODUCT_ANALYTICS + "/{aBestell_ID}")
async def product_analytics_page(aBestell_ID: str):
    if rm.checkManuelUrlChange(True): return rm.goto(rm.MAIN_PAGE)

    main_bar()
    nav_bar()
    await productAnalytics.get_analytics_page(aBestell_ID)


# Starten
ui.run(title="Lernfeld 5 - Admin", host='0.0.0.0', port=8080)