"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessUpdated
    target = ExternalProcessTarget()
