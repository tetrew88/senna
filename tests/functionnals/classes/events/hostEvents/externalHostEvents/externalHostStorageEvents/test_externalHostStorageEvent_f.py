"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostStorageEvent
    target = ExternalHostTarget()
