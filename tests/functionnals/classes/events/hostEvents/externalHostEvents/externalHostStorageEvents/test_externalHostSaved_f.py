"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostSaved
    target = ExternalHostTarget()
