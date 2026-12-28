"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSerialized
    target = SennaProcessTarget()
