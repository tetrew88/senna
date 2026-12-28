"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessLifeCycleEvents.externalProcessRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalProcessRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalProcessRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalProcessRefreshed
    target = ExternalProcessTarget()
