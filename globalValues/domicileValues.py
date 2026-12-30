"""domicile values"""
# maximum number of characters of the name and of the status of a domicile, of the name and of the type of a place
MAX_DOMICILE_NAME_LENGTH = 100

# maximum length, width and height (in meters) of a domicile and of a place: a bigger number is a mistake
MAX_DOMICILE_DIMENSION = 100000

# maximum number of characters of the path of the plan (2D) and of the model (3D) of a domicile and of a place
MAX_DOMICILE_FILE_LENGTH = 200

# status proposed for a domicile: a domicile accepts also an other text, a user or a mod can add its own status
DOMICILE_STATUS_OCCUPIED = "occupied"
DOMICILE_STATUS_EMPTY = "empty"
DOMICILE_STATUS_NIGHT = "night"
DOMICILE_STATUS_HOLIDAY = "holiday"
DOMICILE_STATUSES = [DOMICILE_STATUS_OCCUPIED, DOMICILE_STATUS_EMPTY, DOMICILE_STATUS_NIGHT, DOMICILE_STATUS_HOLIDAY]

# types proposed for a room: a room accepts also an other text, a user or a mod can add its own types
ROOM_TYPE_LIVING_ROOM = "livingRoom"
ROOM_TYPE_DINING_ROOM = "diningRoom"
ROOM_TYPE_KITCHEN = "kitchen"
ROOM_TYPE_PANTRY = "pantry"
ROOM_TYPE_BEDROOM = "bedroom"
ROOM_TYPE_CHILD_BEDROOM = "childBedroom"
ROOM_TYPE_GUEST_BEDROOM = "guestBedroom"
ROOM_TYPE_DRESSING_ROOM = "dressingRoom"
ROOM_TYPE_BATHROOM = "bathroom"
ROOM_TYPE_TOILET = "toilet"
ROOM_TYPE_OFFICE = "office"
ROOM_TYPE_LIBRARY = "library"
ROOM_TYPE_PLAYROOM = "playroom"
ROOM_TYPE_HOME_CINEMA = "homeCinema"
ROOM_TYPE_GYM = "gym"
ROOM_TYPE_ENTRANCE = "entrance"
ROOM_TYPE_HALLWAY = "hallway"
ROOM_TYPE_STAIRS = "stairs"
ROOM_TYPE_LAUNDRY_ROOM = "laundryRoom"
ROOM_TYPE_STORAGE_ROOM = "storageRoom"
ROOM_TYPE_TECHNICAL_ROOM = "technicalRoom"
ROOM_TYPE_WORKSHOP = "workshop"
ROOM_TYPE_CELLAR = "cellar"
ROOM_TYPE_ATTIC = "attic"
ROOM_TYPE_VERANDA = "veranda"
ROOM_TYPE_GARAGE = "garage"
ROOM_TYPES = [ROOM_TYPE_LIVING_ROOM, ROOM_TYPE_DINING_ROOM, ROOM_TYPE_KITCHEN, ROOM_TYPE_PANTRY, ROOM_TYPE_BEDROOM, ROOM_TYPE_CHILD_BEDROOM, ROOM_TYPE_GUEST_BEDROOM, ROOM_TYPE_DRESSING_ROOM, ROOM_TYPE_BATHROOM, ROOM_TYPE_TOILET, ROOM_TYPE_OFFICE, ROOM_TYPE_LIBRARY, ROOM_TYPE_PLAYROOM, ROOM_TYPE_HOME_CINEMA, ROOM_TYPE_GYM, ROOM_TYPE_ENTRANCE, ROOM_TYPE_HALLWAY, ROOM_TYPE_STAIRS, ROOM_TYPE_LAUNDRY_ROOM, ROOM_TYPE_STORAGE_ROOM, ROOM_TYPE_TECHNICAL_ROOM, ROOM_TYPE_WORKSHOP, ROOM_TYPE_CELLAR, ROOM_TYPE_ATTIC, ROOM_TYPE_VERANDA, ROOM_TYPE_GARAGE]

# types proposed for an exterior: an other text is accepted too
EXTERIOR_TYPE_GARDEN = "garden"
EXTERIOR_TYPE_VEGETABLE_GARDEN = "vegetableGarden"
EXTERIOR_TYPE_TERRACE = "terrace"
EXTERIOR_TYPE_BALCONY = "balcony"
EXTERIOR_TYPE_COURTYARD = "courtyard"
EXTERIOR_TYPE_DRIVEWAY = "driveway"
EXTERIOR_TYPE_PARKING = "parking"
EXTERIOR_TYPE_POOL = "pool"
EXTERIOR_TYPE_SHED = "shed"
EXTERIOR_TYPE_GREENHOUSE = "greenhouse"
EXTERIOR_TYPES = [EXTERIOR_TYPE_GARDEN, EXTERIOR_TYPE_VEGETABLE_GARDEN, EXTERIOR_TYPE_TERRACE, EXTERIOR_TYPE_BALCONY, EXTERIOR_TYPE_COURTYARD, EXTERIOR_TYPE_DRIVEWAY, EXTERIOR_TYPE_PARKING, EXTERIOR_TYPE_POOL, EXTERIOR_TYPE_SHED, EXTERIOR_TYPE_GREENHOUSE]

# folder of the domiciles in the folder .senna of the user, with their file and the log of their changes
DOMICILES_FOLDER_NAME = "domiciles"
DOMICILES_FILE_NAME = "domiciles.sen"
DOMICILES_LOG_FILE_NAME = "domiciles.log"