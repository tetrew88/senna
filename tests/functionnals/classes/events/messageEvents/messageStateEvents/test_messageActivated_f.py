"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageStateEvents.messageActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageActivated
    target = MessageTarget()
