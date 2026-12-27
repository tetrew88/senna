"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageModificationDenied
    target = MessageTarget()
