"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTimeToLiveUpdated
    target = ExternalProcessTarget()
