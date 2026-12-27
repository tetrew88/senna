"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageUnregistered
    target = MessageTarget()
