"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTimeToLiveResetted
    target = ExternalProcessTarget()
