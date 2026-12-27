"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostRegistered
    target = ExternalHostTarget()
