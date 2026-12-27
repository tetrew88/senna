"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageLoaded
    target = MessageTarget()
