"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageInitialized
    target = MessageTarget()
