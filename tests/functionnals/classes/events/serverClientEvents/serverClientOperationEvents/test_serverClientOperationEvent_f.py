"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientOperationEvents.serverClientOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientOperationEvent
    target = ServerClientTarget()
