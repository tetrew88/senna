"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessUpdated
    target = ExternalProcessTarget()
