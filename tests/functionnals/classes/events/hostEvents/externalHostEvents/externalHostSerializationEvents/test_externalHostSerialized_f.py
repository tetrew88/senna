"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSerialized
    target = ExternalHostTarget()
