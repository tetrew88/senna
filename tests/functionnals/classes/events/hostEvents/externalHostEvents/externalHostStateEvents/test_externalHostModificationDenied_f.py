"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostModificationDenied
    target = ExternalHostTarget()
