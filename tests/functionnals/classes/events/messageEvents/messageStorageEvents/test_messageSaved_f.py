"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageSaved
    target = MessageTarget()
