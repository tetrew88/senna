"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageStorageEvent
    target = MessageTarget()
