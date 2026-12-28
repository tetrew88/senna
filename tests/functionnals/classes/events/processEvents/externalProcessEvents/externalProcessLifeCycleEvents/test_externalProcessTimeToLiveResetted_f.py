"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessTimeToLiveResetted
    target = ExternalProcessTarget()
