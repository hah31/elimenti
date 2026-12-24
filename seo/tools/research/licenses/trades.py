"""Map a listing's category (or, if it has none, its license class or name) to a trade group."""
import re
CAT={
 'General contracting and remodeling':['contractor','building_or_construction_service','home_developer','altering_and_remodeling_contractor','bathroom_remodeling','kitchen_remodeling','builder','building_contractor','handyman','home_service','damage_restoration','fire_and_water_damage_restoration','water_damage_restoration','home_builder'],
 'Electrical':['electrician','electrical_contractor','solar_installation','generator_installation_repair','lighting_contractor'],
 'HVAC':['hvac_service','air_duct_cleaning_service'],
 'Plumbing':['plumbing','septic_service','plumbing_service','water_heater_installation_repair'],
 'Roofing':['roofing','gutter_service','roofing_contractor','siding'],
 'Landscaping and tree care':['landscaping','gardener','tree_service','lawn_service','irrigation_service','artificial_turf','landscape_contractor'],
 'Painting':['painting','painting_contractor'],
 'Concrete, masonry and excavation':['masonry_concrete','masonry_contractor','paving_contractor','excavation_service','road_contractor','demolition_service','foundation_repair','stone_and_masonry','concrete_contractor','well_drilling','stucco_service','waterproofing'],
 'Flooring, tile and countertops':['flooring_contractor','tiling','countertop_installation','wood_flooring','hardwood_flooring'],
 'Other trades':['carpenter','fence_and_gate_sales_service','garage_door_service','windows_installation','insulation_installation','drywall_service','pool_and_hot_tub_service','pool_cleaning','deck_and_railing_sales_service','fire_protection_service','patio_covers','door_sales_service','glass_and_mirror_sales_service','cabinet_sales_service','home_automation','awning_supplier','welder','elevator_service','fireplace_service','chimney_sweep','swimming_pool_contractor','kitchen_and_bath_contractor','closet_remodeling','structural_engineer_x','pool_builder','swimming_pool'],
}
C2T={c:t for t,cs in CAT.items() for c in cs}
CACLS=[('Electrical',r'\bC-?10\b|\bC-?46\b'),('HVAC',r'\bC-?20\b'),('Plumbing',r'\bC-?36\b|\bC-?42\b'),('Roofing',r'\bC-?39\b'),('Landscaping and tree care',r'\bC-?27\b|\bD-?49\b|\bC-?49\b'),('Painting',r'\bC-?33\b'),('Concrete, masonry and excavation',r'\bC-?8\b|\bC-?29\b|\bC-?12\b|\bC-?21\b|\bC-?57\b|\bC-?35\b|\bA\b'),('Flooring, tile and countertops',r'\bC-?15\b|\bC-?54\b'),('General contracting and remodeling',r'\bB\b|\bB-?2\b')]
KW=[('Electrical',r'\belectric|\bsolar\b'),('HVAC',r'\bhvac\b|heating|air condition|\bcooling\b|\brefrigeration\b|mechanical|\bhvacr\b'),('Plumbing',r'plumb|\brooter\b|\bdrain|\bsewer\b|septic'),('Roofing',r'\broof|gutter|\bsiding\b'),('Landscaping and tree care',r'landscap|\btree\b|\blawn\b|irrigation|\bgarden|hardscap'),('Painting',r'\bpaint'),('Concrete, masonry and excavation',r'concrete|masonry|excavat|paving|asphalt|demolition|grading|foundation|drilling'),('Flooring, tile and countertops',r'floor|\btile\b|granite|countertop|\bmarble\b|\bstone\b'),('Other trades',r'\bfenc|garage door|overhead door|insulation|drywall|\bpool|\bdeck|cabinet|carpentr|window|\bglass\b|\bdoor'),('General contracting and remodeling',r'construct|contract|build|remodel|renovat|restoration|\bhomes\b|handyman|improvement|develop')]
def trade(cat,name,cls,st):
    if cat in C2T: return C2T[cat]
    if cat: return None            # a listing in some other line of business
    n=(name or '').lower()
    for t,rx in KW:
        if re.search(rx,n): return t
    c=' '.join(cls or [])
    if st=='CA':
        for t,rx in CACLS:
            if re.search(rx,c): return t
    low=c.lower()
    for t,rx in KW[:-1]:
        if re.search(rx,low): return t
    if 'general' in low or 'electrical' in low: return 'Electrical' if 'electrical' in low else 'General contracting and remodeling'
    return None
