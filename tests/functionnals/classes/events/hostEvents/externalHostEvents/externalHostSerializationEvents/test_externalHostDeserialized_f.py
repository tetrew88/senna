"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostSerializationEvents.externalHostDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostDeserialized
    target = ExternalHostTarget()
