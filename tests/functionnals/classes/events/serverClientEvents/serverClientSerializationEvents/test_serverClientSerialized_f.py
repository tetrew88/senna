"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientSerializationEvents.serverClientSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientSerialized
    target = ServerClientTarget()
