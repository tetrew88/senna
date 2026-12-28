"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessInitialized
    target = ExternalProcessTarget()
