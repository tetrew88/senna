"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageRegistered
    target = MessageTarget()
