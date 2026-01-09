
while true
do
    echo ""
    echo "=== MENÚ DE SEGURIDAD ==="
    echo "1) Ver intentos de acceso fallidos"
    echo "2) Listar usuarios activos"
    echo "3) Mostrar puertos abiertos"
    echo "4) Salir"
    read -p "Seleccione una opción (1-4): " opcion

    if [ "$opcion" == "1" ]; then
        echo ""
        echo "Intentos de acceso fallidos:"
        grep "Failed password" /var/log/auth.log
        read -p "Presione ENTER para continuar"

    elif [ "$opcion" == "2" ]; then
        echo ""
        echo "Usuarios con sesión activa:"
        who
        read -p "Presione ENTER para continuar"

    elif [ "$opcion" == "3" ]; then
	echo ""
	echo "Puertos abiertos" ss-tuln
	red -p " Presione ENTER para continuar"

    elif [ "$opcion" == "4" ]; then
        echo "Saliendo del programa..."

    elif [ "$opcion" == "4" ]; then
        echo "Saliendo del programa..."
        break

    else
        echo "Opción inválida"
    fi
done 
