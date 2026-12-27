"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostDeserialized
    target = ExternalHostTarget()
