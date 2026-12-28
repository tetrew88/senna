"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessDeserialized
    target = SennaProcessTarget()
