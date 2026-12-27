"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostUnregistered
    target = ExternalHostTarget()
