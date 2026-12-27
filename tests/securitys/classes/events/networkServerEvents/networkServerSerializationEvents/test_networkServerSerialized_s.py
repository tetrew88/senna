"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerSerialized
    target = NetworkServerTarget()
