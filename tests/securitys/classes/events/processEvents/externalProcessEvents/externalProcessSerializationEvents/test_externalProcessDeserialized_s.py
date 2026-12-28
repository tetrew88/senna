"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessSerializationEvents.externalProcessDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessDeserialized
    target = ExternalProcessTarget()
