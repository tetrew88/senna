"""extra import"""
import os

"""core imports"""
from globalValues import BACKUP_CATEGORY_HOME
from globalValues import BACKUP_CONTENT_REFUSED
from globalValues import BACKUP_FILE_NOT_READ
from globalValues import BACKUP_FILE_NOT_WRITTEN
from globalValues import BACKUP_FILE_OTHER_CATEGORY
from globalValues import BACKUP_FILE_VERSION
from globalValues import BACKUPS_FILE_NAME
from globalValues import BACKUPS_LOG_FILE_NAME
from globalValues import MAX_AUTOMATIC_BACKUPS
from globalValues import MAX_BACKUP_CONTENT_LENGTH
from globalValues import MAX_BACKUPS
from classes.backups.backup import Backup
from classes.storages.sharedElementManager import *
from classes.tools.fileTools.jsonFileTool import JsonFileTool
from classes.tools.timeTools.timeTool import TimeTool

"""basic values"""
BASIC_DESCRIPTION = "instance of backup manager"
BASIC_CLASS_DESCRIPTION = "class which keeps the backups of the choices of the users, puts them back, and copies them in a file for another computer"

class BackupManager(SharedElementManager):
    """
        class which keeps the backups of the choices of the users, puts them back, and copies them in a file for another computer:

            the manager does not know what a content means: the program gives it, and receives it back in restore_backup

            security:
                the name, the owner and the content of a backup are never in the log, in an event or in an error
                an exported file is readable by everybody: the owner is not written in it
                an imported file comes from elsewhere: the program must check its content before using it

            example:
                manager = BackupManager.create_computer_manager(backupsDirectory)

                manager.save_backup(home, BACKUP_CATEGORY_HOME, "tetrew", "Avant Noël")
                backup = manager.get_backups(BACKUP_CATEGORY_HOME, "tetrew")[0]        # the newest one
                manager.restore_backup(backup.uuid, interface.put_home)                # put_home receives the content, and returns True if it is accepted
                manager.export_backup(backup.uuid, "/media/usb/home.senna-backup.json")

            heritage:
                MainClass
                ElementManager
                SharedElementManager

            parameters:
                id: int
                readOnly: bool
                isActive: bool
                instanceVersion: int
                classId: int
                classCode: int
                classLevel: int (0: default, 1: low, 2: medium, 3: high)
                className: str
                classDescription: str
                classType: str
                description: str
                extraData: dict
                tags: list
                sourceName: str
                timeToLive: int (in seconds, 0: immortal)
                priority: int (0: default, 1: low, 2: medium, 3: high)

                managerName: str
                logFilePath: str

            properties:
                readOnly: allow to know if the class is locked, a locked class can not be modified (bool)

                identifications informations:
                    id: id of the element (int)
                    uuid: unique identifier of the element, created automatically (str) (readonly)
                    sourceName: identification of the source of the class (str)

                life cycle of the class:
                    timeToLive: duration of validity of the element in seconds, counted since the last modification (int (0: immortal))
                    instantiationDatetime: datetime of the creation of the class, in UTC (datetime) (readonly)
                    strInstantiationDatetime: text in the local time of the computer (str) (readonly)
                    instantiationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                    update informations:
                        instanceVersion: version of the instance, increased by 1 at each modification (int)
                        lastModificationDatetime: datetime of the last modification of the class, in UTC (datetime)
                        strLastModificationDatetime: text in the local time of the computer (str) (readonly)
                        lastModificationDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)

                main class informations:
                    classType: type of class (str)
                    classId: id of the class (int)
                    classCode: code of the class (int(hexa))
                    classLevel: level of the class (int (0: default, 1: low, 2: medium, 3: high))
                    className: name of the class (str)
                    classDescription: description of the class (str)

                manager informations:
                    managerName: name of the manager, written in its log (str)
                    logFilePath: path of the log where the events are written, "" for write nothing (str)
                    managerIsOpen: allow to know if the manager received its storage, see open (bool) (readonly)

                extra:
                    description: description of the element (str)
                    extraData: used for store extra data of the element, the keys must be str (dict)
                    tags: list of tag (list(str))
                    checksum: fingerprint of the content of the class, it changes if an attribute changes (str) (readonly)
                    priority: priority of the element (int (0: default, 1: low, 2: medium, 3: high))

                status informations:
                    isActive: allow to know if the element is active (bool)
                    isConform: allow to know if the class is conform, all its attributes have an awaited value (bool) (readonly)
                    isExpired: allow to know if the class is expired, its timeToLive is exceeded (bool) (readonly)

            methods:
                __init__: init of the class, raise an error if a value is not conform

                static methods:
                    check_attribute_type_conformity: method used for check if an attribute has the awaited type (return: bool)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: BackupManager)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: BackupManager)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: BackupManager)
                    create_computer_manager: method used by the programs for share the backups kept in a folder of this computer (return: BackupManager)

                methods of the mother:
                    get_element_class: method used for get the class of the elements kept by the manager (its daughters are accepted with it) (return: class)
                    get_max_elements_count: method used for get the maximum number of backups kept: a new one is refused after it (return: int)
                    check_element_before_adding: method used for check if a backup is complete enough to be kept: an empty one is refused (return: bool)

                get methods:
                    get_backups: method used for get the backups, the newest one first (return: list(Backup))
                    get_backup: method used for get a backup (return: Backup (None if it is unknown))

                saving methods:
                    save_backup: method used for copy the choices of a user (return: bool (False if a value is not conform or if it can not be saved))
                    create_backup: method used for create a backup without keeping it (date: iso text in UTC, "" for now) (return: Backup (None if a value is not conform))
                    add_backup: method used for keep a backup (return: bool (False if it is not conform, empty, already kept, if there are too many backups, or if it can not be saved))
                    add_automatic_backup: method used by save_backup for keep an automatic backup: the oldest ones of the same owner leave their place (return: bool (True if the last one has the same content: there is nothing to keep))
                    rename_backup: method used for change the name of a backup (return: bool)

                restoring methods:
                    restore_backup: method used for give back the content of a backup to the program which created it (return: bool)

                file methods:
                    export_backup: method used for copy a backup in a readable file, for another computer: the owner is not written in it (return: bool (False if the backup is unknown or if the file can not be written))
                    read_backup_file: method used for read an exported file, without keeping it (return: Backup (None if it is not the file of a backup, if it is too long, or if it comes from a newer senna))
                    import_backup: method used for keep the backup of an exported file (category: the other ones are refused, "" for accept all of them) (return: Backup (None if the file is refused or if the backup can not be saved))

                removing methods:
                    remove_backup: method used for remove a backup (return: bool (False if it is unknown or if the storage can not be written))

                event methods:
                    get_event_classes: method used for get the classes of the events and of the errors created by the manager (return: dict ({operation: class}))
                    get_event_text: method used for get the text of an event written in the log, with the category of the backup (return: str)
    """

    def __init__(self, managerName: str = "", logFilePath: str = "", id: int = 0, readOnly: bool = True, classType: str = "BackupManager", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "BackupManager", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            # only the default values are different: the mother checks and keeps all the attributes
            SharedElementManager.__init__(self,
                                          managerName=managerName,
                                          logFilePath=logFilePath,
                                          id=id,
                                          readOnly=readOnly,
                                          classType=classType,
                                          description=description,
                                          extraData=extraData,
                                          classId=classId,
                                          classLevel=classLevel,
                                          classCode=classCode,
                                          className=className,
                                          isActive=isActive,
                                          instanceVersion=instanceVersion,
                                          classDescription=classDescription,
                                          tags=tags,
                                          sourceName=sourceName,
                                          timeToLive=timeToLive,
                                          priority=priority
                                          )
        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def create_computer_manager(backupsDirectory: str):
        """
            method used by the programs for share the backups kept in a folder of this computer
            (if they can not be read, nothing is kept: see is_available)

                return:
                    BackupManager
        """
        manager = BackupManager(managerName="backups", logFilePath=os.path.join(backupsDirectory, BACKUPS_LOG_FILE_NAME), readOnly=False)
        manager.open_encrypted_storage(os.path.join(backupsDirectory, BACKUPS_FILE_NAME))

        return manager

    ###methods###
    """methods of the mother"""
    def get_element_class(self):
        """
            method used for get the class of the elements kept by the manager (its daughters are accepted with it)

                return:
                    class
        """
        return Backup

    def get_max_elements_count(self):
        """
            method used for get the maximum number of backups kept: a new one is refused after it

                return:
                    int
        """
        return MAX_BACKUPS

    def check_element_before_adding(self, element: Backup):
        """
            method used for check if a backup is complete enough to be kept: an empty one is refused

                return:
                    bool
        """
        return element.backupContent != {}

    """get methods"""
    def get_backups(self, category: str = "", owner: str = None, isAutomatic: bool = None):
        """
            method used for get the backups, the newest one first
                - category: "" for all the categories
                - owner: None for all the owners, "" for the backups without owner
                - isAutomatic: None for all the backups

                return:
                    list(Backup)
        """
        backups = []

        for backup in self.get_elements():
            if category in ("", backup.backupCategory) and owner in (None, backup.backupOwner) and isAutomatic in (None, backup.backupIsAutomatic):
                backups.append(backup)

        # kept in the order of their creation
        backups.reverse()

        return backups

    def get_backup(self, backupUuid: str):
        """
            method used for get a backup

                return:
                    Backup (None if it is unknown)
        """
        return self.get_element(backupUuid)

    """saving methods"""
    def save_backup(self, content: dict, category: str = BACKUP_CATEGORY_HOME, owner: str = "", name: str = "", isAutomatic: bool = False):
        """
            method used for copy the choices of a user
            (automatic: nothing is written if the last automatic one has the same content, and the oldest ones leave their place)

                return:
                    bool (False if a value is not conform or if it can not be saved)
        """
        success = False
        backup = self.create_backup(content, category, owner, name, isAutomatic)

        if backup is not None and isAutomatic:
            success = self.add_automatic_backup(backup)
        else:
            # add_backup refuses None and sends the error
            success = self.add_backup(backup)

        return success

    def create_backup(self, content: dict, category: str, owner: str, name: str, isAutomatic: bool, date: str = ""):
        """
            method used for create a backup without keeping it (date: iso text in UTC, "" for now)

                return:
                    Backup (None if a value is not conform)
        """
        backup = None

        if date == "":
            date = TimeTool.datetime_to_iso_format(TimeTool.get_current_utc_datetime(), useUtc=True)

        try:
            backup = Backup(backupName=name, backupCategory=category, backupOwner=owner, backupDate=date, backupIsAutomatic=isAutomatic, backupContent=content, readOnly=False)
        except Exception as error:
            # the text of the error is not kept: the content is private
            backup = None

        return backup

    def add_backup(self, backup: Backup):
        """
            method used for keep a backup

                return:
                    bool (False if it is not conform, empty, already kept, if there are too many backups, or if it can not be saved)
        """
        return self.add_element(backup)

    def add_automatic_backup(self, backup: Backup):
        """
            method used by save_backup for keep an automatic backup: the oldest ones of the same owner leave their place
            (the new one is written before: nothing is lost if it can not be saved)

                return:
                    bool (True if the last one has the same content: there is nothing to keep)
        """
        success = False
        lastBackups = self.get_backups(backup.backupCategory, backup.backupOwner, True)

        if lastBackups != [] and lastBackups[0].backupContent == backup.backupContent:
            success = self.readOnly == False
        elif self.add_backup(backup):
            self.erase_elements(self.get_backups(backup.backupCategory, backup.backupOwner, True)[MAX_AUTOMATIC_BACKUPS:])
            success = True

        return success

    def rename_backup(self, backupUuid: str, name: str):
        """
            method used for change the name of a backup

                return:
                    bool
        """
        return self.update_element(backupUuid, {"backupName": name})

    """restoring methods"""
    def restore_backup(self, backupUuid: str, method):
        """
            method used for give back the content of a backup to the program which created it
            (method: it receives a copy of the content, and returns True if it used it)

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            backup = self.get_backup(backupUuid)

            if backup is None:
                self.emit_element_event("notFound")
            else:
                try:
                    success = method(backup.get_content_copy()) == True
                except Exception as error:
                    # an error in the program or in a mod never stops senna
                    success = False

                if success:
                    self.emit_element_event("restored", backup)
                else:
                    self.emit_element_event("failedRestore", backup, BACKUP_CONTENT_REFUSED)

        return success

    """file methods"""
    def export_backup(self, backupUuid: str, filePath: str):
        """
            method used for copy a backup in a readable file, for another computer: the owner is not written in it

                return:
                    bool (False if the backup is unknown or if the file can not be written)
        """
        success = False

        if self.readOnly == False:
            backup = self.get_backup(backupUuid)

            if backup is None:
                self.emit_element_event("notFound")
            else:
                data = {"backupFileVersion": BACKUP_FILE_VERSION, "backupName": backup.backupName, "backupCategory": backup.backupCategory, "backupDate": backup.backupDate, "backupContent": backup.backupContent}
                success = JsonFileTool.write_json_file(filePath, data) == True

                if success:
                    self.emit_element_event("exported", backup)
                else:
                    self.emit_element_event("failedExport", backup, BACKUP_FILE_NOT_WRITTEN)

        return success

    def read_backup_file(self, filePath: str, owner: str = ""):
        """
            method used for read an exported file, without keeping it

                return:
                    Backup (None if it is not the file of a backup, if it is too long, or if it comes from a newer senna)
        """
        backup = None

        try:
            # the file comes from elsewhere: a too long one is not read (an accent can take several bytes)
            if os.path.isfile(filePath) and os.path.getsize(filePath) <= MAX_BACKUP_CONTENT_LENGTH * 4:
                data = JsonFileTool.read_json_file(filePath, defaultValue=None)

                if self.check_attribute_type_conformity(data, dict) and data.get("backupFileVersion") == BACKUP_FILE_VERSION:
                    backup = self.create_backup(data.get("backupContent"), data.get("backupCategory"), owner, data.get("backupName", ""), False, data.get("backupDate", ""))
        except (OSError, TypeError, ValueError) as error:
            # path which is not conform, or file removed since
            backup = None

        return backup

    def import_backup(self, filePath: str, owner: str = "", category: str = ""):
        """
            method used for keep the backup of an exported file (category: the other ones are refused, "" for accept all of them)

                return:
                    Backup (None if the file is refused or if the backup can not be saved)
        """
        importedBackup = None

        if self.readOnly == False:
            backup = self.read_backup_file(filePath, owner)

            if backup is None:
                self.emit_element_event("failedImport", None, BACKUP_FILE_NOT_READ)
            elif category not in ("", backup.backupCategory):
                self.emit_element_event("failedImport", backup, BACKUP_FILE_OTHER_CATEGORY)
            elif self.add_backup(backup):
                self.emit_element_event("imported", backup)
                importedBackup = backup

        return importedBackup

    """removing methods"""
    def remove_backup(self, backupUuid: str):
        """
            method used for remove a backup

                return:
                    bool (False if it is unknown or if the storage can not be written)
        """
        return self.remove_element(backupUuid)

    """event methods"""
    def get_event_classes(self):
        """
            method used for get the classes of the events and of the errors created by the manager
            (imported here: these classes import Backup)

                return:
                    dict ({operation: class})
        """
        from classes.events.backupEvents.backupStorageEvents.backupRegistered import BackupRegistered
        from classes.events.backupEvents.backupLifeCycleEvents.backupUpdated import BackupUpdated
        from classes.events.backupEvents.backupStorageEvents.backupUnregistered import BackupUnregistered
        from classes.events.backupEvents.backupOperationEvents.backupRestored import BackupRestored
        from classes.events.backupEvents.backupOperationEvents.backupExported import BackupExported
        from classes.events.backupEvents.backupOperationEvents.backupImported import BackupImported
        from classes.events.errors.backupErrors.backupStorageErrors.failedRegisterBackup import FailedRegisterBackup
        from classes.events.errors.backupErrors.backupLifeCycleErrors.failedUpdateBackup import FailedUpdateBackup
        from classes.events.errors.backupErrors.backupStorageErrors.failedUnregisterBackup import FailedUnregisterBackup
        from classes.events.errors.backupErrors.backupOperationErrors.backupNotFound import BackupNotFound
        from classes.events.errors.backupErrors.backupOperationErrors.failedRestoreBackup import FailedRestoreBackup
        from classes.events.errors.backupErrors.backupOperationErrors.failedExportBackup import FailedExportBackup
        from classes.events.errors.backupErrors.backupOperationErrors.failedImportBackup import FailedImportBackup

        return {
            **SharedElementManager.get_event_classes(self),
            "registered": BackupRegistered,
            "updated": BackupUpdated,
            "unregistered": BackupUnregistered,
            "restored": BackupRestored,
            "exported": BackupExported,
            "imported": BackupImported,
            "failedRegister": FailedRegisterBackup,
            "failedUpdate": FailedUpdateBackup,
            "failedUnregister": FailedUnregisterBackup,
            "failedRestore": FailedRestoreBackup,
            "failedExport": FailedExportBackup,
            "failedImport": FailedImportBackup,
            "notFound": BackupNotFound
        }

    def get_event_text(self, event: Event):
        """
            method used for get the text of an event written in the log, with the category of the backup
            (never its name, its owner or its content: they are private)

                return:
                    str
        """
        text = SharedElementManager.get_event_text(self, event)
        category = getattr(event, "targetBackupCategory", "")

        if category != "":
            text = f"{text} ({category})"

        return text
