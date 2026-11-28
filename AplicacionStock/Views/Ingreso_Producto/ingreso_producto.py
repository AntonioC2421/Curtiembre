from django.shortcuts import render, redirect
from django.contrib import messages
from AplicacionStock.models import Producto, Proveedor, TipoProducto, Sede, ProductoSede

def Add_Product(request):
    if request.method == 'POST':
        try:
            # Captura de datos 
            nombre = request.POST.get('nombre')
            imagen = request.FILES.get('imagen')
            sede_id = request.POST.get('sede')
            stock_sede = request.POST.get('stock_sede')
            
            # Texto ingresado por cliente para luego filtrarlos
            proveedor_nombre = request.POST.get('proveedor_nombre')
            tipo_producto_nombre = request.POST.get('tipo_producto_nombre')
            
            # Gestionamos Proveedor (lo buscamos o lo creamos si no existe)
            proveedor, created = Proveedor.objects.get_or_create(nombre__iexact=proveedor_nombre.strip(), defaults={'nombre': proveedor_nombre.strip()})
            
            # Gestionamos Tipo de Producto (lo buscamos o lo creamos si no existe)
            tipo_producto, created = TipoProducto.objects.get_or_create(nombre__iexact=tipo_producto_nombre.strip(), defaults={'nombre': tipo_producto_nombre.strip()})
            
            # Obtenemos la Sede seleccionada
            sede = Sede.objects.get(id=sede_id)
            
            # Creamos el Producto
            nuevo_producto, _ = Producto.objects.get_or_create(
                nombre=nombre,
                proveedor=proveedor,
                tipo_producto=tipo_producto,
                defaults={'imagen':imagen}
            )
            
            # Creamos la relación en ProductoSede
            object_producto_sede, created = ProductoSede.objects.get_or_create(
                producto= nuevo_producto,
                sede= sede,
                defaults= {'stock_sede' : stock_sede}
            )
            if not created:
                object_producto_sede.stock_sede += int(stock_sede)
                object_producto_sede.save()
            
            messages.success(request, "¡Producto registrado y stock asignado con éxito!")
            return redirect('IngresoProducto')
            
        except Exception as e:
            messages.error(request, f"Ocurrió un error al registrar el producto: {e}")

    # Contexto para poblar los datalists y los radios de sedes en tu template
    data = {
        'proveedores': Proveedor.objects.all(),
        'tipos_producto': TipoProducto.objects.all(),
        'sede': Sede.objects.all()
    }

    data_register = {
        'productos': ProductoSede.objects.order_by('-id')[:10]
    }
    
    return render(request, 'template_aplicacion/ingreso_producto.html', {'data': data, 'registros': data_register})