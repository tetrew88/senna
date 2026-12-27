"""extra import"""
import hmac
import json
import secrets
from datetime import datetime, timezone

"""core imports"""
from globalValues import MAX_MESSAGE_AGE
from globalValues import MESSAGE_SIGNATURE_ALGORITHM
from globalValues import MESSAGE_SIGNATURE_LENGTH
from globalValues import MIN_SECRET_KEY_LENGTH
from globalValues import SECRET_KEY_SIZE
from classes.mainClass import *
from classes.registries.classRegistry import *

"""basic values"""
BASIC_DESCRIPTION = "instance of message"
BASIC_CLASS_DESCRIPTION = "class which contains what a program sends to another program"

class Message(MainClass):
    """
        class which contains what a program sends to another program: an event, an error, or a request

            life of a message:
                the sender creates the message, puts a content in it, signs it, then sends it (to_bytes)
                the recipient builds it again (__init_from_bytes__), checks its signature and its age, then reads its content

            the signature proves that the message comes from a program which knows the secret key, and that nothing was changed:
                a signed message is locked, like a closed envelope
                to change it: unlock it, modify it, then sign it again

            the signature does not hide the content: somebody who listens to the network can read it

            heritage:
                MainClass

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

                messageSender: str
                messageRecipient: str
                messageSubject: str
                messageContentName: str
                messageContent: dict
                messageDatetime: datetime
                messageSignature: str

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

                message informations:
                    messageSender: name of the program which sends the message (str)
                    messageRecipient: name of the program which must receive the message (str)
                    messageSubject: short text which says what the message is, example: "getTemperature" (str)
                    messageContentName: name in the registry of the class of the content (str ("" if the content is a simple dict))
                    messageContent: content of the message, an instance is kept as its dict (dict)
                    messageDatetime: datetime of the creation of the message, then of its signature, in UTC (datetime) (readonly)
                    strMessageDatetime: text in the local time of the computer (str) (readonly)
                    messageDatetimeIsoFormat: iso text in UTC, used for save and transmit the datetime (str) (readonly)
                    messageSignature: signature written by sign (str ("" if the message is not signed)) (readonly)
                    messageIsSigned: allow to know if the message has a signature, use check_signature for know if it is good (bool) (readonly)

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
                    check_content_conformity: method used for check if a value can be the content of a message (return: bool)
                    check_signature_conformity: method used for check if a value can be a signature (return: bool)
                    check_secret_key_conformity: method used for check if a value can be a secret key (return: bool)
                    create_secret_key: method used for create a new secret key, to copy in all the programs (return: str)
                    __init_from_dict__: method used for initialize the class from a dict, written in MainClass (return: Message)
                    __init_from_json__: method used for initialize the class from json value, written in MainClass (return: Message)
                    __init_from_bytes__: method used for initialize the class from bytes value, written in MainClass (return: Message)

                check methods:
                    check_messageSender_conformity: method used for check the conformity of the messageSender attribute (return: bool)
                    check_messageRecipient_conformity: method used for check the conformity of the messageRecipient attribute (return: bool)
                    check_messageSubject_conformity: method used for check the conformity of the messageSubject attribute (return: bool)
                    check_messageContentName_conformity: method used for check the conformity of the messageContentName attribute (return: bool)
                    check_messageContent_conformity: method used for check the conformity of the messageContent attribute (return: bool)
                    check_messageDatetime_conformity: method used for check the conformity of the messageDatetime attribute (return: bool)
                    check_messageSignature_conformity: method used for check the conformity of the messageSignature attribute (return: bool)
                    check_attributes_conformity: method used for check the conformity of all attributes of the class (return: bool)

                content methods:
                    set_content_from_instance: method used for put an instance (event, error...) in the message (return: bool)
                    create_content_instance: method used for build again the instance put in the message (return: class instance (None if it is refused))

                signature methods:
                    sign: method used for date, lock and sign the message, to call just before sending it (return: bool)
                    check_signature: method used for check that the message was signed with the same key and never changed since (return: bool)
                    is_recent: method used for check that the message was signed a short time ago (return: bool)
                    compute_signature: method used for get the signature that the message must have (return: str ("" if it is not possible))

                update methods:
                    update: used for update the class from a dict, the unknown keys are ignored (return: bool)

                trans type methods:
                    to_dict: used for trans type the class in dict (return: dict ({} if the class is not conform))
                    from_dict: used for set the class from dict, the class does not change if a data is bad (return: bool)

                base methods:
                    __str__: text of the class, without its content and its signature (return: str (NOT_CONFORM_TEXT if the class is not conform))

            (the secret key is never kept by the message: it is given to sign and to check_signature)
            (the clone of a signed message is another message: its signature is not good, unlock it and sign it)
    """

    def __init__(self, messageSender: str = "", messageRecipient: str = "", messageSubject: str = "", messageContentName: str = "", messageContent: dict = None, messageDatetime: datetime = None, messageSignature: str = "", id: int = 0, readOnly: bool = True, classType: str = "Message", description: str = BASIC_DESCRIPTION, extraData: dict = None, classId: int = 0, classLevel: int = 0, classCode: int = 0, className: str = "Message", isActive: bool = True, instanceVersion: int = 1, classDescription: str = BASIC_CLASS_DESCRIPTION, tags: list = None, sourceName: str = BASIC_SOURCE_NAME, timeToLive: int = 0, priority: int = 0):
        try:
            MainClass.__init__(self,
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

            if self.check_attribute_type_conformity(messageSender, str):
                if self.check_attribute_type_conformity(messageRecipient, str):
                    if self.check_attribute_type_conformity(messageSubject, str):
                        if self.check_attribute_type_conformity(messageContentName, str):
                            if messageContent is None or self.check_content_conformity(messageContent):
                                if messageDatetime is None or self.check_attribute_type_conformity(messageDatetime, datetime):
                                    if self.check_signature_conformity(messageSignature):
                                        self._messageSender = messageSender
                                        self._messageRecipient = messageRecipient
                                        self._messageSubject = messageSubject
                                        self._messageContentName = messageContentName

                                        # copy: the dict given can be changed later without effect on the message
                                        if messageContent is None:
                                            self._messageContent = {}
                                        else:
                                            self._messageContent = copy.deepcopy(messageContent)

                                        if messageDatetime is None:
                                            self._messageDatetime = datetime.now(timezone.utc)
                                        else:
                                            self._messageDatetime = self.get_utc_datetime(messageDatetime)

                                            if self._messageDatetime is None:
                                                raise ValueError("messageDatetime is out of the dates known by python")

                                        self._messageSignature = messageSignature
                                    else:
                                        raise TypeError("messageSignature must be a signature given by sign, or an empty str")
                                else:
                                    raise TypeError("messageDatetime must be datetime")
                            else:
                                raise TypeError("messageContent must be a dict which can be written in json")
                        else:
                            raise TypeError("messageContentName must be str")
                    else:
                        raise TypeError("messageSubject must be str")
                else:
                    raise TypeError("messageRecipient must be str")
            else:
                raise TypeError("messageSender must be str")

        except Exception as error:
            raise error

    ###static methods###
    @staticmethod
    def check_content_conformity(content):
        """
            method used for check if a value can be the content of a message: a dict which is the same after its travel in json

                examples:
                    {"room": "kitchen", "values": [1, 2.5, None]} -> True
                    {1: "kitchen"} -> False (json changes the key 1 in "1")
                    {"room": MainClass()} -> False (use set_content_from_instance)

                return:
                    bool
        """
        contentIsConform = False

        if MainClass.check_attribute_type_conformity(content, dict):
            try:
                contentIsConform = json.loads(json.dumps(content)) == content
            except Exception as error:
                contentIsConform = False

        return contentIsConform

    @staticmethod
    def check_signature_conformity(signature):
        """
            method used for check if a value can be a signature: 64 characters between 0 and f, or "" for a message which is not signed
            (it does not say if the signature is good: check_signature does it)

                return:
                    bool
        """
        signatureIsConform = False

        if MainClass.check_attribute_type_conformity(signature, str):
            if signature == "":
                signatureIsConform = True

            elif len(signature) == MESSAGE_SIGNATURE_LENGTH and all(character in "0123456789abcdef" for character in signature):
                signatureIsConform = True

        return signatureIsConform

    @staticmethod
    def check_secret_key_conformity(secretKey):
        """
            method used for check if a value can be a secret key: a text of 32 characters or more

                return:
                    bool
        """
        secretKeyIsConform = False

        if MainClass.check_attribute_type_conformity(secretKey, str) and len(secretKey) >= MIN_SECRET_KEY_LENGTH:
            try:
                # the signature needs bytes: some damaged texts can not be converted
                secretKey.encode(BYTES_ENCODING)
                secretKeyIsConform = True
            except Exception as error:
                secretKeyIsConform = False

        return secretKeyIsConform

    @staticmethod
    def create_secret_key():
        """
            method used for create a new secret key: the same key must be copied in all the programs which talk together
            (keep it in a config file, never in the code, in a log or in an event)

                return:
                    str (64 characters)
        """
        # secrets: random values which can not be guessed, random is not made for that
        return secrets.token_hex(SECRET_KEY_SIZE)

    ###Properties###
    @property
    def messageSender(self):
        return self._messageSender

    @messageSender.setter
    def messageSender(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._messageSender = value
                self.update_update_informations()
            else:
                raise TypeError("messageSender must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def messageRecipient(self):
        return self._messageRecipient

    @messageRecipient.setter
    def messageRecipient(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._messageRecipient = value
                self.update_update_informations()
            else:
                raise TypeError("messageRecipient must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def messageSubject(self):
        return self._messageSubject

    @messageSubject.setter
    def messageSubject(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._messageSubject = value
                self.update_update_informations()
            else:
                raise TypeError("messageSubject must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def messageContentName(self):
        return self._messageContentName

    @messageContentName.setter
    def messageContentName(self, value):
        if self.readOnly == False:
            if self.check_attribute_type_conformity(value, str):
                self._messageContentName = value
                self.update_update_informations()
            else:
                raise TypeError("messageContentName must be str")
        else:
            raise PermissionError("readOnly class")

    @property
    def messageContent(self):
        # locked class: a copy is given, its modification has no effect on the class
        if self.readOnly:
            return copy.deepcopy(self._messageContent)

        return self._messageContent

    @messageContent.setter
    def messageContent(self, value):
        if self.readOnly == False:
            if self.check_content_conformity(value):
                self._messageContent = copy.deepcopy(value)
                self.update_update_informations()
            else:
                raise TypeError("messageContent must be a dict which can be written in json")
        else:
            raise PermissionError("readOnly class")

    @property
    def messageDatetime(self):
        return self._messageDatetime

    @messageDatetime.setter
    def messageDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def strMessageDatetime(self):
        return MainClass.get_str_datetime(self.messageDatetime)

    @strMessageDatetime.setter
    def strMessageDatetime(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def messageDatetimeIsoFormat(self):
        return self.messageDatetime.isoformat()

    @messageDatetimeIsoFormat.setter
    def messageDatetimeIsoFormat(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def messageSignature(self):
        return self._messageSignature

    @messageSignature.setter
    def messageSignature(self, value):
        raise PermissionError("readOnly attribute")

    @property
    def messageIsSigned(self):
        return self.messageSignature != ""

    @messageIsSigned.setter
    def messageIsSigned(self, value):
        raise PermissionError("readOnly attribute")

    ###methods###
    """check methods"""
    def check_messageSender_conformity(self):
        """
            method used for check the messageSender attribute conformity

                return:
                    bool
        """
        messageSenderIsConform = False

        if self.check_attribute_type_conformity(self.messageSender, str):
            messageSenderIsConform = True

        return messageSenderIsConform

    def check_messageRecipient_conformity(self):
        """
            method used for check the messageRecipient attribute conformity

                return:
                    bool
        """
        messageRecipientIsConform = False

        if self.check_attribute_type_conformity(self.messageRecipient, str):
            messageRecipientIsConform = True

        return messageRecipientIsConform

    def check_messageSubject_conformity(self):
        """
            method used for check the messageSubject attribute conformity

                return:
                    bool
        """
        messageSubjectIsConform = False

        if self.check_attribute_type_conformity(self.messageSubject, str):
            messageSubjectIsConform = True

        return messageSubjectIsConform

    def check_messageContentName_conformity(self):
        """
            method used for check the messageContentName attribute conformity

                return:
                    bool
        """
        messageContentNameIsConform = False

        if self.check_attribute_type_conformity(self.messageContentName, str):
            messageContentNameIsConform = True

        return messageContentNameIsConform

    def check_messageContent_conformity(self):
        """
            method used for check the messageContent attribute conformity

                return:
                    bool
        """
        messageContentIsConform = False

        if self.check_content_conformity(self._messageContent):
            messageContentIsConform = True

        return messageContentIsConform

    def check_messageDatetime_conformity(self):
        """
            method used for check the messageDatetime attribute conformity

                return:
                    bool
        """
        messageDatetimeIsConform = False

        if self.check_attribute_type_conformity(self.messageDatetime, datetime):
            messageDatetimeIsConform = True

        return messageDatetimeIsConform

    def check_messageSignature_conformity(self):
        """
            method used for check the messageSignature attribute conformity

                return:
                    bool
        """
        messageSignatureIsConform = False

        if self.check_signature_conformity(self.messageSignature):
            messageSignatureIsConform = True

        return messageSignatureIsConform

    def check_attributes_conformity(self):
        """
            method used for check the conformity of all attributes of the class

                return:
                    bool
        """
        attributesAreConform = False

        # the attributes of the message first: the mother computes the checksum, which needs a good content
        if (self.check_messageSender_conformity() and self.check_messageRecipient_conformity()
                and self.check_messageSubject_conformity() and self.check_messageContentName_conformity()
                and self.check_messageContent_conformity() and self.check_messageDatetime_conformity()
                and self.check_messageSignature_conformity()):
            if MainClass.check_attributes_conformity(self):
                attributesAreConform = True

        return attributesAreConform

    """content methods"""
    def set_content_from_instance(self, instance: MainClass, registry: ClassRegistry):
        """
            method used for put an instance of the core or of a mod in the message: an event, an error...
            (the registry gives the name of its class, the recipient gives this name to its own registry)

                example:
                    message.set_content_from_instance(RamAlmostFull(), registry)

                return:
                    bool (False if the message is locked, if the instance is not conform, or if its class is not in the registry)
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(instance, MainClass) and self.check_attribute_type_conformity(registry, ClassRegistry):
                contentName = registry.get_class_name(instance)
                content = instance.to_dict()

                # {}: to_dict refuses to give the data of an instance which is not conform
                if contentName != "" and content != {} and self.check_content_conformity(content):
                    self._messageContentName = contentName
                    self._messageContent = copy.deepcopy(content)
                    self.update_update_informations()
                    success = True

        return success

    def create_content_instance(self, registry: ClassRegistry, awaitedClass: type = MainClass):
        """
            method used for build again the instance put in the message by set_content_from_instance
            (check the signature before: the content of an unknown sender must not be used)
            (awaitedClass: any other class is refused, example: Event for accept only the events and the errors)

                example:
                    message.create_content_instance(registry, Event) -> the same RamAlmostFull

                return:
                    class instance (None if the content is a simple dict, or if the registry refuses it)
        """
        instance = None

        if self.check_attribute_type_conformity(registry, ClassRegistry) and self.messageContentName != "":
            instance = registry.create_instance_from_dict(self.messageContent, self.messageContentName, awaitedClass)

        return instance

    """signature methods"""
    def sign(self, secretKey: str):
        """
            method used for sign the message, to call just before sending it:
                - the message takes the current datetime
                - it is locked
                - its signature is written

                return:
                    bool (False if the message is locked, not conform, or if the secret key is not conform)
        """
        success = False

        if self.readOnly == False and self.check_secret_key_conformity(secretKey):
            # if the signature is not possible, the message takes back these values
            backup = self.__dict__.copy()

            try:
                self._messageDatetime = datetime.now(timezone.utc)

                # before the signature: the lock changes the update informations, which are signed too
                self.lock()
                self._messageSignature = self.compute_signature(secretKey)

                if self.messageIsSigned:
                    success = True

            except Exception as error:
                success = False

            if not success:
                self.__dict__.update(backup)

        return success

    def check_signature(self, secretKey: str):
        """
            method used for check that the message was signed with the same secret key, and that nothing was changed since
            (a good message can be sent again by somebody else: check also is_recent, and refuse a uuid already received)

                return:
                    bool
        """
        signatureIsGood = False

        if self.messageIsSigned:
            awaitedSignature = self.compute_signature(secretKey)

            # compare_digest: the duration of the comparison is always the same, == would help somebody to guess the signature
            if awaitedSignature != "" and hmac.compare_digest(awaitedSignature, self.messageSignature):
                signatureIsGood = True

        return signatureIsGood

    def is_recent(self, maxAge: float = MAX_MESSAGE_AGE):
        """
            method used for check that the message was signed a short time ago
            (maxAge: maximum difference in seconds between the hour of the message and the hour of this computer)

                return:
                    bool
        """
        messageIsRecent = False

        # True and False are refused: python takes them for 1 and 0
        if self.check_attribute_type_conformity(maxAge, (int, float)) and self.check_attribute_type_conformity(maxAge, bool) == False:
            age = (datetime.now(timezone.utc) - self.messageDatetime).total_seconds()

            # abs: the clock of the sender can be a little ahead, but a message of tomorrow is refused too
            if abs(age) <= maxAge:
                messageIsRecent = True

        return messageIsRecent

    def compute_signature(self, secretKey: str):
        """
            method used for get the signature that the message must have with this secret key
            (all the data of the message are signed, except the signature, the checksum, and the datetimes in the local time of the computer)

                return:
                    str ("" if the message or the secret key is not conform)
        """
        signature = ""

        if self.check_secret_key_conformity(secretKey):
            try:
                data = self.to_dict(excludeChecksum=True)

                if data != {}:
                    del data["messageSignature"]

                    # only the texts of the message itself: its content is signed exactly as it is sent
                    for key in LOCAL_DATETIME_KEYS:
                        data.pop(key, None)

                    # same travel as the message sent: the sender and the recipient sign exactly the same text
                    receivedData = json.loads(json.dumps(data))

                    # sort_keys: the order of the keys must not change the result
                    signedText = json.dumps(receivedData, sort_keys=True)
                    signature = hmac.new(secretKey.encode(BYTES_ENCODING), signedText.encode(BYTES_ENCODING), MESSAGE_SIGNATURE_ALGORITHM).hexdigest()

            except Exception as error:
                signature = ""

        return signature

    """update methods"""
    def update(self, updateData: dict):
        """
            method used for update the class from a dict, the unknown keys are ignored

                return:
                    bool
        """
        success = False

        if self.readOnly == False:
            if self.check_attribute_type_conformity(updateData, dict):
                for key in updateData.keys():
                    if key == "messageSender":
                        self.messageSender = updateData[key]
                        success = True

                    elif key == "messageRecipient":
                        self.messageRecipient = updateData[key]
                        success = True

                    elif key == "messageSubject":
                        self.messageSubject = updateData[key]
                        success = True

                    elif key == "messageContentName":
                        self.messageContentName = updateData[key]
                        success = True

                    elif key == "messageContent":
                        self.messageContent = updateData[key]
                        success = True

                    else:
                        pass

                # the mother updates its own attributes
                if MainClass.update(self, updateData):
                    success = True

        return success

    """trans type methods"""
    def to_dict(self, excludeChecksum: bool = False):
        """
            method used for trans type class to dict
            (excludeChecksum: True for a dict without the checksum)

                return:
                    dict ({} if the class is not conform)
        """
        superData = False
        data = {}

        if self.check_conformity():
            superData = MainClass.to_dict(self, excludeChecksum)

            if self.check_attribute_type_conformity(superData, dict):
                data = {
                    'messageSender': self.messageSender,
                    'messageRecipient': self.messageRecipient,
                    'messageSubject': self.messageSubject,
                    'messageContentName': self.messageContentName,
                    'messageContent': self.messageContent,
                    'strMessageDatetime': self.strMessageDatetime,
                    'messageDatetimeIsoFormat': self.messageDatetimeIsoFormat,
                    'messageSignature': self.messageSignature
                }

                # add the attributes of the mother
                data.update(superData)

        return data

    def from_dict(self, data: dict):
        """
            method used for set the class from dict, the class does not change if a data is bad

                return:
                    bool
        """
        success = False

        if self.check_attribute_type_conformity(data, dict):
            if self.readOnly == False:
                # if a data is bad, the class takes back these values
                backup = self.__dict__.copy()

                try:
                    self.messageSender = data['messageSender']
                    self.messageRecipient = data['messageRecipient']
                    self.messageSubject = data['messageSubject']
                    self.messageContentName = data['messageContentName']
                    self.messageContent = data['messageContent']

                    if self.check_signature_conformity(data['messageSignature']) == False:
                        raise TypeError("messageSignature must be a signature given by sign, or an empty str")

                    # _messageDatetime, _messageSignature: their properties can not be used, they are readonly
                    self._messageDatetime = self.get_utc_datetime_from_iso_format(data['messageDatetimeIsoFormat'])
                    self._messageSignature = data['messageSignature']

                    if MainClass.from_dict(self, data):
                        success = True

                except Exception as error:
                    success = False

                if not success:
                    self.__dict__.update(backup)

        return success

    """base methods"""
    def __str__(self):
        """
            method used for get the text of the class
            (the content can be private: only its name is written)

                return:
                    str (NOT_CONFORM_TEXT if the class is not conform)
        """
        if self.check_conformity():
            return (f"{MainClass.__str__(self)}\
                messageSender: {self.messageSender}\n\
                messageRecipient: {self.messageRecipient}\n\
                messageSubject: {self.messageSubject}\n\
                messageContentName: {self.messageContentName}\n\
                strMessageDatetime: {self.strMessageDatetime}\n\
                messageDatetimeIsoFormat: {self.messageDatetimeIsoFormat}\n\
                messageIsSigned: {self.messageIsSigned}\n")
        else:
            return NOT_CONFORM_TEXT
