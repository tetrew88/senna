"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTimeToLiveUpdated
    target = ExternalProcessTarget()
