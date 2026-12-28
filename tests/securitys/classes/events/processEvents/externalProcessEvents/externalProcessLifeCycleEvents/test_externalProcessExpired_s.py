"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessExpired
    target = ExternalProcessTarget()
