"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageUnregistered
    target = MessageTarget()
