"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerSerializationEvents.networkServerSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_networkServerSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NetworkServerSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NetworkServerSerialized
    target = NetworkServerTarget()
