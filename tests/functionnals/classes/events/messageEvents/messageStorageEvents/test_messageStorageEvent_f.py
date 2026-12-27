"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageStorageEvent
    target = MessageTarget()
