"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostSerialized
    target = ExternalHostTarget()
