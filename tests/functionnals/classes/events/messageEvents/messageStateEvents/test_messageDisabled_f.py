"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageDisabled
    target = MessageTarget()
