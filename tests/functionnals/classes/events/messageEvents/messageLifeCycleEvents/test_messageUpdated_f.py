"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageUpdated
    target = MessageTarget()
