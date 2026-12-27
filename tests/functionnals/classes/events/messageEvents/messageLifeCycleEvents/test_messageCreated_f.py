"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageCreated
    target = MessageTarget()
