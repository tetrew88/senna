"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerializationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientSerializationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientSerializationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientSerializationEvent
    target = ServerClientTarget()
