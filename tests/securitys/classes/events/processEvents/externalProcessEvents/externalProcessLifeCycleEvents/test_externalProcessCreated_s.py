"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessCreated
    target = ExternalProcessTarget()
