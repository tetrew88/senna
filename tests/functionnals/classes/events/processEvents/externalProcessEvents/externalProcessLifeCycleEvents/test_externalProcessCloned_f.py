"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessCloned
    target = ExternalProcessTarget()
