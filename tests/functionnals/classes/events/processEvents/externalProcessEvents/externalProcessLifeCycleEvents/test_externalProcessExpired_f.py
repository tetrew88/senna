"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessExpired
    target = ExternalProcessTarget()
