"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientDeserialized
    target = ServerClientTarget()
