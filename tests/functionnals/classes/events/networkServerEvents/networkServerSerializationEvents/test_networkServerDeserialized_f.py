"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerDeserialized
    target = NetworkServerTarget()
