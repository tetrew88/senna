"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostRegistered import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostRegistered_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostRegistered

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostRegistered
    target = ExternalHostTarget()
