"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessCloned
    target = ExternalProcessTarget()
