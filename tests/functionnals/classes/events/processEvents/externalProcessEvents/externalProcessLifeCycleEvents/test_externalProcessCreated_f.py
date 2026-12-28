"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessCreated
    target = ExternalProcessTarget()
