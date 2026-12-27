"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStorageEvents.messageRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageRegistered
    target = MessageTarget()
