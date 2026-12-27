"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageLoaded
    target = MessageTarget()
