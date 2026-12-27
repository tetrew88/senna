"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageLifeCycleEvents.messageInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_messageInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MessageInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MessageInitialized
    target = MessageTarget()
