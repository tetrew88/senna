"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostModificationDenied
    target = ExternalHostTarget()
