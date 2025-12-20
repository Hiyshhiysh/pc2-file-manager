from flask import Blueprint, request, jsonify
import modmanager

api_bp = Blueprint('api', __name__)

# mod stuf

@api_bp.route("/api/delete_mod", methods=["POST"])
def delete_mod():
    try:
        data = request.get_json()
        mod_id = data.get('mod_id')
        modmanager.delete_mod(mod_id)
        return jsonify({'success': True, 'mod_id': mod_id})
    except:
        raise
        return jsonify({'success': False})

@api_bp.route("/api/install_mod", methods=["POST"])
def install_mod():
    try:
        data = request.get_json()
        path = data.get('path')
        modmanager.install_mod(path)
        return jsonify({'success': True})
    except:
        return jsonify({'success': False})
    
@api_bp.route("/api/fix_mod", methods=["POST"])
def fix_mod():
    try:
        data = request.get_json()
        mod_id = data['mod_id']
        result,intendedModId = modmanager.attempt_fix_mod(mod_id)
        if result == 0:
            return jsonify({'success': True, 'mod_id': intendedModId})
        else:
            return jsonify({'success': False, 'error':result})
    except:
        return jsonify({'success': False})
    
@api_bp.route("/api/set_mod_enabled", methods=["POST"])  
def set_mod_enabled():
    try:
        print("ok lets try this")
        data = request.get_json()
        mod_id = data['mod_id']
        enabled = data['enabled']
        print("got the data, do the thing")
        result = modmanager.set_mod_enabled(mod_id,enabled)
        print("thing attempted")
        if result == 0:
            return jsonify({'success': True})
        else:
            raise Exception()
    except:
        return jsonify({'success': False})

@api_bp.route("/api/open_mod_folder", methods=["POST"])    
def open_mod_folder():
    try:
        data = request.get_json()
        mod_id = data['mod_id']
        modmanager.open_mod_folder(mod_id)
        return jsonify({'success': True})
    except:
        raise
        return jsonify({'success': False})