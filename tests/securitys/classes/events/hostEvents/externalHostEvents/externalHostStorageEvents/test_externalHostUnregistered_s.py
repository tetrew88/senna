"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostUnregistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostUnregistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostUnregistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostUnregistered
    target = ExternalHostTarget()
