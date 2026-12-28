"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessInitialized
    target = ExternalProcessTarget()
