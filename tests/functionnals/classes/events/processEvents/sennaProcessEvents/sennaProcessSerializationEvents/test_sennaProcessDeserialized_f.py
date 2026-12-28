"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessDeserialized
    target = SennaProcessTarget()
