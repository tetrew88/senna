"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStorageEvents.externalHostLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLoaded
    target = ExternalHostTarget()
