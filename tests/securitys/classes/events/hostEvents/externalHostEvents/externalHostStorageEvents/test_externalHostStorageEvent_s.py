"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostStorageEvent
    target = ExternalHostTarget()
