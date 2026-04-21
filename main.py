import flet as ft 
from db import main_db


def main(page: ft.Page):
    page.title = 'ProductList'
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column(spacing=20)
    filter_type = "all"


    def load_products():
        product_list.controls.clear()
        for product_id, product, completed in main_db.get_products(filter_type=filter_type):
            product_list.controls.append(view_products(product_id=product_id, product_text=product, completed=completed))
        page.update()


    def view_products(product_id, product_text, completed=None):
        product_field = ft.TextField(read_only=True, value=product_text, expand=True)

        checkbox_product = ft.Checkbox(value=bool(completed),on_change=lambda e: toggle_product(product_id=product_id, completed=e.control.value))



        def toggle_product(product_id, completed):
            main_db.update_product(product_id=product_id, completed=completed)
            page.update()

        def delete_product(_):
            main_db.delete_product(product_id=product_id)
            if product_row in product_list.controls:
                product_list.controls.remove(product_row)
            page.update()


        
        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_product)
        

        product_row = ft.Row([
            checkbox_product,
            product_field,
            delete_button
        ])

        return product_row
    

    def add_product_db(_):
        if product_input.value:
            product_text = product_input.value
            product_id = main_db.add_product(product=product_text)
            print(f'Продукт с ID {product_id} успешно добавлен!')
            product_list.controls.append(view_products(product_id=product_id, product_text=product_text))
            product_input.value = ""
            page.update()


    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_products()


    product_input = ft.TextField(label='Введите товар',expand=True,on_submit=add_product_db)
    add_product_button = ft.ElevatedButton('ADD',on_click=add_product_db,icon=ft.Icons.ADD)

    main_object = ft.Row([product_input, add_product_button]) 

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все', on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('Не купленные', on_click=lambda e: set_filter('uncompleted')),
        ft.ElevatedButton('Купленные', on_click=lambda e: set_filter('completed'))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

   
    page.add(main_object, filter_buttons, product_list)
    load_products()

 
if __name__ == "__main__":
    main_db.init_db()
    ft.app(main)