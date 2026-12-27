"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageSaved import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageSaved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageSaved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageSaved
    target = MessageTarget()
